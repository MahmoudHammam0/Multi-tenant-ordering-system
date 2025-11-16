from rest_framework import permissions
from django.utils import timezone


class CanManageProducts(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.role in ['admin', 'operator']


class CanManageOrders(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method == 'POST':
            return request.user.role != 'viewer'
        return True

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        if request.user.role == 'admin':
            return True

        if request.user.role == 'operator':
            return obj.created_at.date() == timezone.now().date()

        return False
