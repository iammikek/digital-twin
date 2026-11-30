<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [mcrypt.algorithms_dir](#ini.mcrypt.algorithms-dir) | `null` | `INI_ALL` |  |
| [mcrypt.modes_dir](#ini.mcrypt.modes-dir) | `null` | `INI_ALL` |  |

Mcrypt configuration options

`mcrypt.algorithms_dir` `string`  
The directory that contains the algorithms. Defaults to the directories compiled within libmcrypt, which is typically */usr/local/lib/libmcrypt*. See `mcrypt_list_algorithms` for additional details.

`mcrypt.modes_dir` `string`  
The directory that contains the modes. Defaults to the directories compiled within libmcrypt, which is typically */usr/local/lib/libmcrypt*. See `mcrypt_list_modes` for additional details.
