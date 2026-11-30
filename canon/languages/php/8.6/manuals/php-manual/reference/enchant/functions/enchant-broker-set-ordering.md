<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-broker-set-ordering.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_broker_set_ordering

Declares a preference of dictionaries to use for the language

# Description

    bool enchant_broker_set_ordering(EnchantBroker $broker, string $tag, string $ordering)

Declares a preference of dictionaries to use for the language described/referred to by 'tag'. The ordering is a comma delimited list of provider names. As a special exception, the "\*" tag can be used as a language tag to declare a default ordering for any language that does not explicitly declare an ordering.

# Parameters

`tag`  
Language tag. The special "\*" tag can be used as a language tag to declare a default ordering for any language that does not explicitly declare an ordering.

`ordering`  
Comma delimited list of provider names

# Return Values

# Errors/Exceptions

Throws a ValueError if `tag` or `ordering` is empty.

# Changelog

| Version | Description                                              |
|---------|----------------------------------------------------------|
| 8.5.0   | Now throws a ValueError if `tag` or `ordering` is empty. |
