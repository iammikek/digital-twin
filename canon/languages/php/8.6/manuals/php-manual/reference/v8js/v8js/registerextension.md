<!-- Source: PHP Documentation, php/doc-en, reference/v8js/v8js/registerextension.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

V8Js::registerExtension

Register Javascript extensions for V8Js

# Description

    bool V8Js::registerExtension(string $extension_name, string $script, [array $dependencies = array()], [bool $auto_enable = false])

Registers passed Javascript `script` as extension to be used in `V8Js` contexts.

# Parameters

`extension_name`  
Name of the extension to be registered.

`script`  
The Javascript code to be registered.

`dependencies`  
Array of extension names the extension to be registered depends on. Any such extension is enabled automatically when this extension is loaded.

> [!NOTE]
> All extensions, including the dependencies, must be registered before any `V8Js` are created which use them.

`auto_enable`  
If set to `true`, the extension will be enabled automatically in all `V8Js` contexts.

# Return Values

Returns `true` if extension was registered successfully, `false` otherwise.
