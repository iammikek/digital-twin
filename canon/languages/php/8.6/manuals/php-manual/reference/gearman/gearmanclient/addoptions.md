<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/addoptions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::addOptions

Add client options

# Description

    bool GearmanClient::addOptions(int $option)

Adds one or more options to those already set.

# Parameters

`option`  
The options to add. One of the following constants, or a combination of them using the bitwise OR operator (“\|”): `GEARMAN_CLIENT_GENERATE_UNIQUE`, `GEARMAN_CLIENT_NON_BLOCKING`, `GEARMAN_CLIENT_UNBUFFERED_RESULT` or `GEARMAN_CLIENT_FREE_TASKS`.

# Return Values

Always returns `true`.
