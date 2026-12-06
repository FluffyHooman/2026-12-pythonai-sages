class BaseAdmin(admin.ModelAdmin):
    def get_list_display(self, request):
        ld = super().get_list_display(request)
        if not request.user.is_superuser:
            return ld
        if 'is_deleted' not in ld:
            ld.insert(0, 'is_deleted')
            return ld

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(is_deleted=False)

    def delete_model(self, request, obj):
        obj.is_deleted = True
        obj.save()