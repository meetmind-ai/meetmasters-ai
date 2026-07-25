class MeetMindError(Exception):
    """Base exception for the app."""


class AuthenticationError(MeetMindError):
    pass


class AuthorizationError(MeetMindError):
    pass


class WorkspaceAccessError(MeetMindError):
    pass


class NotFoundError(MeetMindError):
    pass


class ValidationError(MeetMindError):
    pass
