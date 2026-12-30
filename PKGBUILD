# Maintainer: Schweinsteiger Pacheco Dias <Schweinsteiger.F@Proton.me>
pkgname=jssw
pkgver=0.1.0
pkgrel=1
pkgdesc="Just a Simple System Watcher - Monitor de sistema simples"
arch=('any')
url="https://github.com/SchweinsteigerF1/Jssw"
license=('MIT')
depends=('python' 'python-rich')
optdepends=(
    'networkmanager'
    'wireplumber'
    'pciutils'
    'glib2'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v.$pkgver.tar.gz")
sha256sums=('SKIP')

package() {
    cd "$srcdir/Jssw-v.$pkgver"
    install -Dm755 "jssw/jssw.py" "$pkgdir/usr/bin/jssw"
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

