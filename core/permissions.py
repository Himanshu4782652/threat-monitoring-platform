from rest_framework import permissions

class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Custom permission to let Admins do anything,
    but restricts Analysts/others to Read-Only (GET, HEAD, OPTIONS).
    """
    def has_permission(self, request, view):
        # Allow read-only methods for authenticated users (Analysts)
        if request.method in permissions.SAFE_METHODS and request.user.is_authenticated:
            return True
        
        # Write permissions are only allowed to Admins
        return request.user.is_staff or request.user.groups.filter(name='Admin').exists()