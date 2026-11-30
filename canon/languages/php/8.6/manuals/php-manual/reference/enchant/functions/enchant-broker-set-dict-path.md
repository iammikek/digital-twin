<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-broker-set-dict-path.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_broker_set_dict_path

Set the directory path for a given backend

# Description

    bool enchant_broker_set_dict_path(EnchantBroker $broker, int $type, string $path)

Set the directory path for a given backend.

# Parameters

`type`  
The type of the dictionaries, i.e. `ENCHANT_MYSPELL` or `ENCHANT_ISPELL`.

`path`  
The path of the dictionary directory.

# Return Values

# Errors/Exceptions

Throws a ValueError if `broker` is not usable, for example if it is uninitialized or was already freed with `enchant_broker_free`. This only happens if the extension has been compiled with Enchant v1.

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.0.0   | This function has been deprecated. |

# Notes

> [!NOTE]
> This function is only available if the extension has been compiled with Enchant v1.

# See Also

enchant_broker_get_dict_path
