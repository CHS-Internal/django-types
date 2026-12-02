#!/bin/sh
# Compare the stubs with a real Django using mypy's stubtest.
# Needs GEOS/GDAL for contrib.gis, so run it on Linux, e.g. in Docker:
#   docker run --rm -v "$PWD:/stubs:ro" -v "$PWD/scripts/stubtest/out:/out" python:3.14 \
#     sh -c "apt-get update -qq && apt-get install -y -qq libgdal-dev >/dev/null && sh /stubs/scripts/stubtest/run.sh"
# Findings land in $OUT/stubtest.txt (default /out); apps' numbered migration files and
# locale files are dropped (django.db.migrations itself is kept).
set -e
DJANGO_SPEC="${DJANGO_SPEC:-django==6.1.*}"
OUT="${OUT:-/out}"
HERE="$(cd "$(dirname "$0")" && pwd)"
STUBS="$(cd "$HERE/../.." && pwd)/django-stubs"

command -v uv >/dev/null || pip install -q uv
uv venv -q -p python3 /tmp/stubtest-venv
VIRTUAL_ENV=/tmp/stubtest-venv uv pip install -q "$DJANGO_SPEC" mypy psycopg jinja2 pyyaml pillow \
  argon2-cffi bcrypt redis pymemcache selenium geoip2 docutils types-PyYAML types-pytz types-docutils
rm -rf /tmp/stubtest-path && mkdir -p /tmp/stubtest-path
cp -r "$STUBS" /tmp/stubtest-path/django
mkdir -p "$OUT"
/tmp/stubtest-venv/bin/python -c 'import django; print("django", django.get_version())'
MYPYPATH=/tmp/stubtest-path PYTHONPATH="$HERE" DJANGO_SETTINGS_MODULE=settings \
  /tmp/stubtest-venv/bin/python -m mypy.stubtest django --mypy-config-file "$HERE/mypy.ini" --concise "$@" \
  2>&1 | grep -v -E 'conf\.locale|\.migrations\.[0-9]'> "$OUT/stubtest.txt" || true
wc -l < "$OUT/stubtest.txt"
