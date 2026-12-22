#!/usr/bin/env bash
# Build rpm packages

set -euo pipefail

build_path="$1"
rpm_spec="$2"
payload_path="$3"
package_arch="$4"
ton_release="$5"
rpm_install_path="$build_path/rpm-install/$package_arch"

rpmbuild_path=$(mktemp -d)
trap 'rm -rf "$rpmbuild_path"' EXIT

mkdir -p "$rpmbuild_path/SOURCES"
tar --create --gzip --file "$rpmbuild_path/SOURCES/ton.tar.gz" \
    -C "$payload_path" .

rpmbuild --define "_topdir $rpmbuild_path" \
         --define "_prefix /usr" \
         --define "_bindir /usr/bin" \
         --define "_libdir /usr/lib" \
         --define "_datadir /usr/share" \
         --define "releasever $ton_release" \
         --target "$package_arch" \
         -v -bb "$rpm_spec"

mkdir -p "$rpm_install_path"
cp "$rpmbuild_path/RPMS/$package_arch/"*.rpm "$rpm_install_path/"
