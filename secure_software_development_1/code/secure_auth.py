"""secure_auth.py - minimal, standard-library-only authentication module.

Secure Software Development 1, Rubric 2 deliverable (Mostafa Hirch, 2026-12-02).

Security measures (each one is explained in Rubric_2_Secure_Coding_Practices.md):
  * Password hashing with scrypt (memory-hard KDF) and a random 16-byte salt per user.
  * Constant-time comparison of hashes with hmac.compare_digest.
  * Password policy: 12-128 characters, upper + lower + digit + symbol,
    not on a common-password list, must not contain the username.
  * Unicode passwords are NFKC-normalised so visually identical input hashes the same.
  * Username allow-list validation with a strict regex (ASCII only, 3-32 chars).
  * Account lockout after 5 consecutive failures for 15 minutes.
  * Generic error messages on login: the caller cannot tell "unknown user",
    "wrong password" and "locked account" apart (no user enumeration).
  * A dummy hash is computed for unknown users so response time does not leak existence.
  * No secrets, keys or default accounts in the code; passwords are never logged.

Users are kept in memory (dict) to keep the example self-contained. A real
application would persist `UserRecord.password_hash` in a database using
parameterised queries.
"""

import hashlib
import hmac
import logging
import re
import secrets
import time
import unicodedata

log = logging.getLogger("secure_auth")

# --- policy constants ----------------------------------------------------------
MIN_PASSWORD_LEN = 12
MAX_PASSWORD_LEN = 128            # upper bound stops hash-DoS with huge inputs
MAX_FAILED_ATTEMPTS = 5
LOCKOUT_SECONDS = 15 * 60

# scrypt cost parameters (OWASP Password Storage Cheat Sheet minimum: N=2^17, r=8, p=1;
# N=2^14 is used here so the unit tests run quickly - raise SCRYPT_N in production).
SCRYPT_N = 2 ** 14
SCRYPT_R = 8
SCRYPT_P = 1
SALT_BYTES = 16
KEY_BYTES = 32

USERNAME_RE = re.compile(r"[a-z][a-z0-9_.-]{2,31}", re.ASCII)
SYMBOL_RE = re.compile(r"[^A-Za-z0-9\s]")

# Small sample of very common passwords; in production use a large breached-password
# list (e.g. the Have I Been Pwned k-anonymity API or a local SecLists file).
COMMON_PASSWORDS = frozenset(p.lower() for p in [
    "password", "password1", "password123", "password123!", "passw0rd!",
    "123456789012", "qwerty123456", "qwertyuiop12", "letmein12345", "welcome12345",
    "admin1234567", "iloveyou1234", "changeme1234", "p@ssw0rd1234", "p@ssword1234!",
    "summer2026!!", "winter2026!!", "abc123456789", "football1234", "monkey123456",
])

GENERIC_LOGIN_ERROR = "Invalid username or password."
GENERIC_REGISTER_ERROR = "Registration failed. Please check the requirements and try again."


class PolicyError(ValueError):
    """Raised when a username or password does not meet the policy.

    The message lists which rules failed. That is acceptable at registration time
    (the user needs to know how to fix the password) but it is never used at login.
    """


class UserRecord(object):
    __slots__ = ("username", "password_hash", "failed", "locked_until")

    def __init__(self, username, password_hash):
        self.username = username
        self.password_hash = password_hash
        self.failed = 0
        self.locked_until = 0.0


# --- validation ------------------------------------------------------------------

def normalize_username(username):
    """Return the canonical username or raise PolicyError. Allow-list, not block-list."""
    if not isinstance(username, str):
        raise PolicyError("Username must be text.")
    candidate = username.strip().lower()
    if not USERNAME_RE.fullmatch(candidate):
        raise PolicyError("Username must be 3-32 characters: a-z first, then a-z, 0-9, '_', '.', '-'.")
    return candidate


def normalize_password(password):
    if not isinstance(password, str):
        raise PolicyError("Password must be text.")
    return unicodedata.normalize("NFKC", password)


def password_problems(password, username=""):
    """Return a list of policy violations (empty list = password accepted)."""
    problems = []
    if not isinstance(password, str):
        return ["Password must be text."]
    pw = unicodedata.normalize("NFKC", password)
    if len(pw) < MIN_PASSWORD_LEN:
        problems.append("at least %d characters" % MIN_PASSWORD_LEN)
    if len(pw) > MAX_PASSWORD_LEN:
        problems.append("at most %d characters" % MAX_PASSWORD_LEN)
        return problems                     # do not run further checks on oversized input
    if not any(c.isupper() for c in pw):
        problems.append("an upper-case letter")
    if not any(c.islower() for c in pw):
        problems.append("a lower-case letter")
    if not any(c.isdigit() for c in pw):
        problems.append("a digit")
    if not SYMBOL_RE.search(pw):
        problems.append("a symbol")
    if pw.lower() in COMMON_PASSWORDS:
        problems.append("not a common password")
    if username and username.lower() in pw.lower():
        problems.append("must not contain the username")
    if "\x00" in pw:
        problems.append("no NUL characters")
    return problems


# --- hashing ---------------------------------------------------------------------

def hash_password(password, salt=None):
    """Return 'scrypt$N$r$p$salt_hex$hash_hex'. A fresh random salt is used per call."""
    pw = normalize_password(password)
    salt = salt if salt is not None else secrets.token_bytes(SALT_BYTES)
    dk = hashlib.scrypt(pw.encode("utf-8"), salt=salt, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P,
                        dklen=KEY_BYTES, maxmem=64 * 1024 * 1024)
    return "scrypt$%d$%d$%d$%s$%s" % (SCRYPT_N, SCRYPT_R, SCRYPT_P, salt.hex(), dk.hex())


def verify_password(password, stored):
    """Constant-time verification. Returns False (never raises) on malformed input."""
    try:
        algo, n, r, p, salt_hex, hash_hex = stored.split("$")
        if algo != "scrypt":
            return False
        pw = normalize_password(password)
        dk = hashlib.scrypt(pw.encode("utf-8"), salt=bytes.fromhex(salt_hex), n=int(n), r=int(r),
                            p=int(p), dklen=len(hash_hex) // 2, maxmem=64 * 1024 * 1024)
        return hmac.compare_digest(dk.hex(), hash_hex)
    except (ValueError, TypeError, AttributeError, PolicyError):
        return False


# Pre-computed hash used for unknown usernames so the timing matches a real check.
_DUMMY_HASH = hash_password(secrets.token_urlsafe(24))


# --- user store --------------------------------------------------------------------

class AuthService(object):
    """Register and authenticate users. `clock` is injectable for lockout tests."""

    def __init__(self, clock=time.monotonic):
        self._users = {}
        self._clock = clock

    def register(self, username, password):
        """Create an account. Raises PolicyError with the list of unmet rules."""
        user = normalize_username(username)
        problems = password_problems(password, user)
        if problems:
            raise PolicyError("Password must contain: " + ", ".join(problems) + ".")
        if user in self._users:
            # Same generic message as other registration failures (limits enumeration).
            raise PolicyError(GENERIC_REGISTER_ERROR)
        self._users[user] = UserRecord(user, hash_password(password))
        log.info("account created: %s", user)          # never log the password
        return user

    def authenticate(self, username, password):
        """Return (ok, message). The failure message is always GENERIC_LOGIN_ERROR."""
        try:
            user = normalize_username(username)
        except PolicyError:
            verify_password("x", _DUMMY_HASH)           # keep timing similar
            return False, GENERIC_LOGIN_ERROR
        if not isinstance(password, str) or len(password) > MAX_PASSWORD_LEN:
            return False, GENERIC_LOGIN_ERROR

        rec = self._users.get(user)
        if rec is None:
            verify_password(password, _DUMMY_HASH)
            log.warning("login failed (unknown user)")
            return False, GENERIC_LOGIN_ERROR

        now = self._clock()
        if rec.locked_until > now:
            log.warning("login refused (account locked): %s", user)
            return False, GENERIC_LOGIN_ERROR
        if rec.locked_until and rec.locked_until <= now:   # lock expired
            rec.locked_until, rec.failed = 0.0, 0

        if verify_password(password, rec.password_hash):
            rec.failed = 0
            log.info("login ok: %s", user)
            return True, "Login successful."

        rec.failed += 1
        if rec.failed >= MAX_FAILED_ATTEMPTS:
            rec.locked_until = now + LOCKOUT_SECONDS
            log.warning("account locked after %d failures: %s", rec.failed, user)
        else:
            log.warning("login failed (%d/%d): %s", rec.failed, MAX_FAILED_ATTEMPTS, user)
        return False, GENERIC_LOGIN_ERROR

    def is_locked(self, username):
        rec = self._users.get(username.strip().lower()) if isinstance(username, str) else None
        return bool(rec and rec.locked_until > self._clock())

    def stored_hash(self, username):
        """For tests/inspection only: the stored hash string (never the password)."""
        return self._users[normalize_username(username)].password_hash
