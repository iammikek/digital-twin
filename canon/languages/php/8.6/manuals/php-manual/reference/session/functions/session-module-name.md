<!-- Source: PHP Documentation, php/doc-en, reference/session/functions/session-module-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

session_module_name

Get and/or set the current session module

# Description

    string session_module_name([string $module = null])

`session_module_name` gets the name of the current session module, which is also known as [session.save_handler](#ini.session.save-handler).

# Parameters

`module`  
If `module` is specified and not `null`, that module will be used instead. Passing `"user"` to this parameter is forbidden. Instead `session_set_save_handler` has to be called to set a user defined session handler.

# Return Values

Returns the name of the current session module, .

# Errors/Exceptions

Throws a ValueError if `module` is `"user"` or contains NUL bytes.

# Changelog

| Version | Description |
|----|----|
| 8.6.0 | A ValueError is now thrown if `module` contains NUL bytes. |
| 8.0.0 | `module` is nullable now. |
| 8.0.0 | A ValueError is now thrown if `module` is `"user"`. |
| 7.2.0 | It is now explicitly forbidden to set the module name to `"user"`. Formerly, this has been silently ignored. |
