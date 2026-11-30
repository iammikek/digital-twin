<!-- Source: PHP Documentation, php/doc-en, reference/filter/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [filter.default](#ini.filter.default) | "unsafe_raw" | `INI_PERDIR` | Deprecated as of PHP 8.1.0. |
| [filter.default_flags](#ini.filter.default-flags) | NULL | `INI_PERDIR` |  |

Filter Configuration Options

`filter.default` `string`  
Filter all `$_GET`, `$_POST`, `$_COOKIE`, `$_REQUEST` and `$_SERVER` data by this filter. Original data can be accessed through `filter_input`.

Must be the name of a filter which can be determined by using `filter_list` and `filter_id`.

> [!NOTE]
> Be careful about the default flags for the default filters. They should be set explicitly. For example, to configure the default filter to behave exactly like `htmlspecialchars` the default flags must be set to `0`, as shown in the example below.
>
> <div class="example">
>
> <div class="title">
>
> Configuring the default filter to act like htmlspecialchars
>
> </div>
>
> ```
> filter.default = full_special_chars
> filter.default_flags = 0
>
>       
> ```
>
> </div>

> [!WARNING]
> This INI setting is deprecated as of PHP 8.1.0.

`filter.default_flags` `int`  
Default flags to apply when the default filter is set. This is set to `FILTER_FLAG_NO_ENCODE_QUOTES` by default for backwards compatibility reasons. See `FILTER_FLAG_*` constants for available flags.
