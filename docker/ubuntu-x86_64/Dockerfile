ARG LINUX_BASE_IMAGE=ubuntu:24.04
FROM ${LINUX_BASE_IMAGE}

ENV DEBIAN_FRONTEND=noninteractive
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8
ENV PIP_DISABLE_PIP_VERSION_CHECK=1
ENV PIP_NO_CACHE_DIR=1

RUN test "$(uname -m)" = "x86_64" \
    && apt-get update \
    && apt-get install -y --no-install-recommends \
      bash binutils ca-certificates curl file fontconfig fonts-noto-cjk \
      gcc g++ make python3 python3-dev python3-pip python3-venv \
      libatomic1 libdbus-1-3 libegl1 libgl1 libglx0 libglvnd0 libice6 \
      libnspr4 libnss3 libsm6 libx11-6 libx11-xcb1 libxext6 libxkbcommon0 \
      libxkbcommon-x11-0 libxrender1 libxcb1 libxcb-cursor0 libxcb-icccm4 \
      libxcb-image0 libxcb-keysyms1 libxcb-render-util0 libxcb-shape0 \
      libxcb-shm0 libxcb-xfixes0 libxcb-xinerama0 libxcb-xkb1 \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m venv --system-site-packages /opt/build-venv

COPY requirements-kylin.txt requirements-table.txt /tmp/document-ocr-requirements/
RUN /opt/build-venv/bin/python -m pip install --upgrade pip setuptools wheel \
    && /opt/build-venv/bin/python -m pip install \
      -r /tmp/document-ocr-requirements/requirements-kylin.txt \
      -r /tmp/document-ocr-requirements/requirements-table.txt \
      "pyinstaller==6.18.0" \
      "pyinstaller-hooks-contrib==2026.0" \
      "pytest>=7.4,<9"

# Runtime libraries loaded directly by PySide6/OpenCV and the bundled
# LibreOffice vendor build. Keep these after the Python layer so dependency
# updates do not invalidate the large wheel cache.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
      libcairo2 libcups2t64 libglib2.0-0t64 libxinerama1 \
    && rm -rf /var/lib/apt/lists/*

RUN /opt/build-venv/bin/python -m pip install "platformdirs==4.4.0"

WORKDIR /workspace
