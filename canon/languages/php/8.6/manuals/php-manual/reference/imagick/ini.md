<!-- Source: PHP Documentation, php/doc-en, reference/imagick/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [imagick.locale_fix](#ini.imagick.locale-fix) | `false` | `INI_ALL` | Available since Imagick 2.1.0 |
| [imagick.progress_monitor](#ini.imagick.progress-monitor) | `false` | `INI_SYSTEM` | Available since Imagick 2.2.2 |
| [imagick.skip_version_check](#ini.imagick.skip-version-check) | `false` | `INI_SYSTEM` | Available since Imagick 3.3.0 |

Imagick configuration options

`imagick.locale_fix` `bool`  
Fixes a drawing bug with locales that use '`,`' as float separators.

`imagick.progress_monitor` `bool`  
Used to enable the image progress monitor.

`imagick.skip_version_check` `bool`  
When Imagick is loaded, it checks the version number of ImageMagick that it was compiled against, with the version number that is currently being used and will give a warning if they don't match. This warning can be suppressed by enabling this ini setting.

Using a version of Imagick that was compiled against a different version of ImageMagick than the one being used is not recommended. Although it may appear to work, it can lead to random crashes or other undefined behaviour.
