<!-- Source: PHP Documentation, php/doc-en, reference/bc/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name                              | Default | Changeable | Changelog |
|-----------------------------------|---------|------------|-----------|
| [bcmath.scale](#ini.bcmath.scale) | "0"     | `INI_ALL`  |           |

BC math configuration options

`bcmath.scale` `int`  
Number of decimal digits for all bcmath functions. See also `bcscale`.

> [!NOTE]
> `BcMath\Number` is not affected by this setting.
