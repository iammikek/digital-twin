<!-- Source: PHP Documentation, php/doc-en, reference/intl/transliterator/createfromrules.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Transliterator::createFromRules

transliterator_create_from_rules

Create transliterator from rules

# Description

    Transliterator Transliterator::createFromRules(string $rules, [int $direction = Transliterator::FORWARD])

    Transliterator transliterator_create_from_rules(string $rules, [int $direction = Transliterator::FORWARD])

Creates a Transliterator from rules.

# Parameters

`rules`  
The rules as defined in Transform Rules Syntax of UTS \#35: Unicode LDML.

`direction`  
The direction, defaults to [Transliterator::FORWARD](#transliterator.constants.forward). May also be set to [Transliterator::REVERSE](#transliterator.constants.reverse).

# Return Values

Returns a `Transliterator` object on success, or `null` on failure.

# See Also

Transliterator::getErrorMessage, Transliterator::create
