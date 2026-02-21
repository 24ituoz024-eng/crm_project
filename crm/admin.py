from django.contrib import admin
from .models import Lead, Client, ClientNote


# =========================
# LEAD ADMIN
# =========================
@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'source', 'status', 'created_at')
    list_filter = ('status', 'source')
    search_fields = ('name', 'email', 'phone')


# =========================
# CLIENT NOTE INLINE
# =========================
class ClientNoteInline(admin.TabularInline):
    model = ClientNote
    extra = 1


# =========================
# CLIENT ADMIN
# =========================
@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'company_name', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('name', 'email', 'company_name')
    inlines = [ClientNoteInline]


# =========================
# CLIENT NOTE ADMIN
# =========================
@admin.register(ClientNote)
class ClientNoteAdmin(admin.ModelAdmin):
    list_display = ('client', 'user', 'created_at')
    search_fields = ('client__name', 'note')
