from app.core.exceptions import AuthorizationError


class PermissionPolicy:
    @staticmethod
    def ensure_access(user_role: str, required_role: str) -> None:
        roles = ["Employee", "Manager", "Admin"]
        if roles.index(user_role) < roles.index(required_role):
            raise AuthorizationError("Insufficient permissions")

    @staticmethod
    def ensure_workspace_access(user_workspace_id: str | None, workspace_id: str) -> None:
        if user_workspace_id is None or user_workspace_id != workspace_id:
            raise AuthorizationError("Workspace access denied")
