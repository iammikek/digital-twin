<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-broker-request-pwl-dict.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_broker_request_pwl_dict

Creates a dictionary using a PWL file

# Description

    EnchantDictionary enchant_broker_request_pwl_dict(EnchantBroker $broker, string $filename)

Creates a dictionary using a PWL file. A PWL file is a personal word file with one word per line.

# Parameters

`filename`  
Path to the PWL file. If there is no such file, a new one will be created if possible.

# Return Values

Returns an `EnchantDictionary` instance on success.

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns an `EnchantDictionary` instance now; previously, a `resource` was returned. |

# See Also

enchant_dict_describe

enchant_broker_dict_exists

enchant_broker_free_dict
