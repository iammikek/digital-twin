<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-gen-id.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_gen_id

Increments the named generator and returns its new value

# Description

    mixed ibase_gen_id(string $generator, [int $increment = 1], [resource $link_identifier = null])

# Return Values

Returns new generator value as integer, or as string if the value is too big.
