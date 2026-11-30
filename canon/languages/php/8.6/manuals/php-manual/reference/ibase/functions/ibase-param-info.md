<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-param-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_param_info

Return information about a parameter in a prepared query

# Description

    array ibase_param_info(resource $query, int $param_number)

Returns an array with information about a parameter after a query has been prepared.

# Parameters

`query`  
An InterBase prepared query handle.

`param_number`  
Parameter offset.

# Return Values

Returns an array with the following keys: `name`, `alias`, `relation`, `length` and `type`.

# See Also

ibase_field_info

ibase_num_params
