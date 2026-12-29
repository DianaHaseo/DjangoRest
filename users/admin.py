from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, Payment


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User

    ordering = ('email',)

    list_display = (
        'id',
        'email',
        'first_name',
        'last_name',
        'phone',
        'city',
        'is_staff',
        'is_active',
    )

    list_display_links = ('email',)

    search_fields = ('email', 'first_name', 'last_name')

    readonly_fields = ('date_joined',)

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Личная информация', {
            'fields': ('first_name', 'last_name', 'phone', 'city', 'avatar')
        }),
        ('Права доступа', {
            'fields': (
                'is_active',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions',
            )
        }),
        ('Даты', {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'email',
                'password1',
                'password2',
                'is_staff',
                'is_active',
            ),
        }),
    )


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'payment_date',
        'paid_course',
        'paid_lesson',
        'amount',
        'payment_method',
    )

    list_filter = ('payment_method', 'payment_date')
    search_fields = ('user__email',)
    ordering = ('-payment_date',)
