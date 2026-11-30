<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-broker-free.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_broker_free

Free the broker resource and its dictionaries

# Description

    bool enchant_broker_free(EnchantBroker $broker)

Free a broker with all its dictionaries. As of PHP 8.0.0, it is recommended to unset the object instead of calling this function.

# Parameters

# Return Values

# Errors/Exceptions

Throws an Error if `broker` still has open dictionaries.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function has been deprecated in favor of unsetting the object. |

# See Also

enchant_broker_init
