<img src="data/com.github.fornaxdev.REFoliate.svg" align="left" style="margin-right:8px"> 
<br><br>

# REFoliate

Удобная читалка электронных книг для Linux (GTK 4 / Libadwaita).

> Форк [Foliate](https://github.com/johnfactotum/foliate) от John Factotum.  
> Автор форка: **Chakalov Vladimir** ([Ins3nsE/foliateRE](https://github.com/Ins3nsE/foliateRE)).

## Изменения в этом форке

- Исправлен сброс масштаба на 100% в EPUB при переходе на новую главу (когда в интерфейсе оставалось прежнее значение).
- Добавлено сохранение и восстановление масштаба индивидуально для каждой книги.
- Добавлено изменение масштаба с помощью `Ctrl + колёсико мыши` (в постраничном режиме и режиме прокрутки).
- Добавлен переключатель **«Одна страница»** в меню просмотра для принудительного переключения между одностраничным и двухстраничным режимами.
- Добавлена кнопка **«Стоп»** в верхней панели на время озвучки текста (TTS), а также автоматическое раскрытие верхней панели при запуске «Озвучить отсюда».
- Добавлены **папки в библиотеке**: создание, переименование (с защитой от дубликатов имён) и удаление папок, перемещение книг в папки через контекстное меню и фильтрация/поиск по папкам.
- Обновлена иконка приложения и добавлен spec-файл для сборки RPM-пакета под Fedora ([refoliate.spec](refoliate.spec)).
- Изменены App ID (`com.github.fornaxdev.REFoliate`) и имя бинарного файла (`refoliate`) во избежание конфликтов с оригинальным Foliate.

![Скриншот](data/screenshots/screenshot.png)

## Установка и сборка

### Зависимости времени выполнения

- `gjs` (>= 1.82)
- `gtk4` (>= 4.12)
- `libadwaita` (>= 1.8; `gir1.2-adw-1` в Debian/Ubuntu)
- `webkitgtk-6.0` (`webkitgtk6.0` в Fedora; `gir1.2-webkit-6.0` в Debian/Ubuntu)

#### Дополнительные зависимости

- Для автоматического переноса слов установите словари переносов, например `hyphen-ru`, `hyphen-en` и т.д. (зависимость WebKitGTK).
- Для озвучки текста (TTS) установите `speech-dispatcher` и голосовой модуль, например `espeak-ng` (`speech-dispatcher-espeak-ng` в Fedora).
- Для отслеживания расположения файлов может использоваться `tracker` (>= 3) и `tracker-miners`.

### Получение исходного кода

Репозиторий использует git-сабмодуль `src/foliate-js`. Клонируйте проект с флагом `--recurse-submodules`:

```bash
git clone --recurse-submodules https://github.com/Ins3nsE/foliateRE.git
```

### Запуск без сборки и установки

Приложение можно запустить напрямую из дерева исходников:

```bash
glib-compile-schemas data
GSETTINGS_SCHEMA_DIR=data gjs -m src/main.js
```

### Сборка и установка из исходников

Для сборки потребуются:
- `meson` (>= 0.59)
- `ninja-build`
- `pkg-config`
- `gettext`

Установка в систему:

```bash
meson setup build
sudo ninja -C build install
```

Удаление:

```bash
sudo ninja -C build uninstall
```

#### Локальная установка без прав root

```bash
meson setup build --prefix $PWD/run
ninja -C build install
GSETTINGS_SCHEMA_DIR=run/share/glib-2.0/schemas ./run/bin/refoliate
```

### Сборка RPM-пакета для Fedora

1. Установите сборочные зависимости:
```bash
sudo dnf install -y rpm-build rpmdevtools meson ninja-build gettext glib2-devel gjs-devel desktop-file-utils appstream
```

2. Подготовьте архив исходников и соберите пакет:
```bash
rpmdev-setuptree
tar --exclude=.git -czf ~/rpmbuild/SOURCES/refoliate-4.0.1.tar.gz --transform 's,^\.,refoliate-4.0.1,' .
rpmbuild -ba refoliate.spec
```

3. Установите собранный пакет:
```bash
sudo dnf install ~/rpmbuild/RPMS/noarch/refoliate-4.0.1-1.*.noarch.rpm
```

## Скриншоты

![Тёмная тема](data/screenshots/dark.png)

![Поиск в Википедии](data/screenshots/lookup.png)

![Метаданные книги](data/screenshots/about.png)

![Аннотации](data/screenshots/annotations.png)

![Всплывающие сноски](data/screenshots/footnote.png)

![Вертикальное письмо](data/screenshots/vertical.png)

## Лицензия

Эта программа является свободным программным обеспечением: вы можете распространять её и/или модифицировать на условиях [GNU General Public License](https://www.gnu.org/licenses/gpl.html) версии 3 или (по вашему выбору) любой более поздней версии.

В составе приложения используются следующие JavaScript-библиотеки:

- [foliate-js](https://github.com/johnfactotum/foliate-js) — лицензия MIT.
- [zip.js](https://github.com/gildas-lormeau/zip.js) — лицензия BSD-3-Clause.
- [fflate](https://github.com/101arrowz/fflate) — лицензия MIT.
- [PDF.js](https://github.com/mozilla/pdf.js) — лицензия Apache License 2.0.
