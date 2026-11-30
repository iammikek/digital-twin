<!-- Source: PHP Documentation, php/doc-en, reference/v8js/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [v8js.max_disposed_contexts](#ini.v8js.max-disposed-contexts) | 25 | `INI_ALL` |  |
| [v8js.flags](#ini.v8js.flags) |  | `INI_ALL` |  |

V8js Configure Options

`v8js.max_disposed_contexts` `int`  
Sets limit for disposed contexts before forcing V8 to do garbage collection.

`v8js.flags` `string`  
Sets V8 command line flags. The list of available flags can be obtained in CLI mode by setting this parameter to `--help`. Example:

<div class="informalexample">

    $ php -r 'ini_set("v8js.flags", "--help"); new V8Js;' | less

            

</div>

> [!NOTE]
> For these flags to be effective in runtime the ini_set() call has to be done before any V8Js objects are instantiated!
