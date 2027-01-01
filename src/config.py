import os

from pathlib import Path


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATABASE_DIR = PROJECT_ROOT / "data"


# --------------------------------------------------
# APPLICATION MODES
# --------------------------------------------------

MODE_ENV_VAR = "ITOPS360_MODE"

LOCAL_MODE = "local"

DEMO_MODE = "demo"

VALID_MODES = (
    LOCAL_MODE,
    DEMO_MODE
)


# --------------------------------------------------
# DATABASE CONFIGURATION
# --------------------------------------------------

LOCAL_DATABASE_FILE = (
    DATABASE_DIR / "itops360.db"
)

DEMO_DATABASE_FILE = (
    DATABASE_DIR / "itops360_demo.db"
)


# --------------------------------------------------
# APPLICATION MODE SELECTION
# --------------------------------------------------

def get_application_mode():

    """
    Return the configured application mode.

    Default to local mode when no environment
    variable is configured.
    """

    mode = os.environ.get(
        MODE_ENV_VAR,
        LOCAL_MODE
    ).strip().lower()

    if mode not in VALID_MODES:

        raise ValueError(
            f"Invalid {MODE_ENV_VAR}: {mode!r}. "
            "Expected 'local' or 'demo'."
        )

    return mode


# --------------------------------------------------
# MODE DETECTION
# --------------------------------------------------

def is_local_mode():

    """
    Return True when running in local mode.
    """

    return get_application_mode() == LOCAL_MODE


def is_demo_mode():

    """
    Return True when running in demo mode.
    """

    return get_application_mode() == DEMO_MODE


# --------------------------------------------------
# DATABASE PATH SELECTION
# --------------------------------------------------

def get_database_path():

    """
    Return the database path for the active mode.
    """

    if is_demo_mode():

        return DEMO_DATABASE_FILE

    return LOCAL_DATABASE_FILE


# --------------------------------------------------
# MONITORING CONFIGURATION
# --------------------------------------------------

def is_monitoring_enabled():

    """
    Allow real system monitoring only in local mode.
    """

    return is_local_mode()
