import os

# stubtest imports every module; models need the app registry ready first.
if os.environ.get("DJANGO_SETTINGS_MODULE"):
    import django

    django.setup()
