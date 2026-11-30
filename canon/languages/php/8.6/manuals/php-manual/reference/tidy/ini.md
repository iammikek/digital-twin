<!-- Source: PHP Documentation, php/doc-en, reference/tidy/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [tidy.default_config](#ini.tidy.default-config) | "" | `INI_SYSTEM` |  |
| [tidy.clean_output](#ini.tidy.clean-output) | "0" | `INI_USER` |  |

Tidy Configuration Options

`tidy.default_config` `string`  
Default path for tidy config file.

`tidy.clean_output` `bool`  
Turns on/off the output repairing by Tidy.

> [!WARNING]
> Do not turn on `tidy.clean_output` if you are generating non-html content such as dynamic images.
