<!-- Source: PHP Documentation, php/doc-en, reference/intl/transliterator/create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Transliterator::create

transliterator_create

Create a transliterator

# Description

    Transliterator Transliterator::create(string $id, [int $direction = Transliterator::FORWARD])

    Transliterator transliterator_create(string $id, [int $direction = Transliterator::FORWARD])

Opens a Transliterator by ID.

# Parameters

`id`  
The ID. A list of all registered transliterator IDs can be retrieved by using Transliterator::listIDs.

`direction`  
The direction, defaults to [Transliterator::FORWARD](#transliterator.constants.forward). May also be set to [Transliterator::REVERSE](#transliterator.constants.reverse).

# Return Values

Returns a `Transliterator` object on success, or `null` on failure.

# See Also

Transliterator::getErrorMessage, Transliterator::\_\_construct
