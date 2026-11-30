<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-broker-get-dict-path.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_broker_get_dict_path

Get the directory path for a given backend

# Description

    string enchant_broker_get_dict_path(EnchantBroker $broker, int $type)

Get the directory path for a given backend.

# Parameters

`type`  
The type of the dictionaries, i.e. `ENCHANT_MYSPELL` or `ENCHANT_ISPELL`.

# Return Values

Returns the path of the dictionary directory on success.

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

enchant_broker_set_dict_path
