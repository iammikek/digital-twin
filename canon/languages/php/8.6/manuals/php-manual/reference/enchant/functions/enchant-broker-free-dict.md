<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-broker-free-dict.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_broker_free_dict

Free a dictionary resource

# Description

    bool enchant_broker_free_dict(EnchantDictionary $dictionary)

Free a dictionary. As of PHP 8.0.0, it is recommended to unset the object instead of calling this function.

# Parameters

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function has been deprecated in favor of unsetting the object. |
| 8.0.0 | `dictionary` expects a `EnchantDictionary` now; previously, a `resource` was expected. |

# See Also

enchant_broker_request_dict

enchant_broker_request_pwl_dict
