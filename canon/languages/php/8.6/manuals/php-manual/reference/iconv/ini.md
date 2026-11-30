<!-- Source: PHP Documentation, php/doc-en, reference/iconv/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [iconv.input_encoding](#ini.iconv.input-encoding) | "" | `INI_ALL` | Deprecated in PHP 5.6.0. |
| [iconv.output_encoding](#ini.iconv.output-encoding) | "" | `INI_ALL` | Deprecated in PHP 5.6.0. |
| [iconv.internal_encoding](#ini.iconv.internal-encoding) | "" | `INI_ALL` | Deprecated in PHP 5.6.0. |

Iconv Configure Options

> [!WARNING]
> Some systems (like IBM AIX) use "ISO8859-1" instead of "ISO-8859-1" so this value has to be used in configuration options and function parameters.

`iconv.input_encoding` `string`  
PHP 5.6 and later users should leave this empty and set [input_encoding](#ini.input-encoding) instead.

`iconv.output_encoding` `string`  
PHP 5.6 and later users should leave this empty and set [output_encoding](#ini.output-encoding) instead.

`iconv.internal_encoding` `string`  
PHP 5.6 and later users should leave this empty and set [`default_charset`](#ini.default-charset) instead.
