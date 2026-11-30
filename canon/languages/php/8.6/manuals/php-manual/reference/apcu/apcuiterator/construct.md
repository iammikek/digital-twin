<!-- Source: PHP Documentation, php/doc-en, reference/apcu/apcuiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

APCUIterator::\_\_construct

Constructs an APCUIterator iterator object

# Description

public

APCUIterator::\_\_construct

array

string

null

search

null

int

format

APC_ITER_ALL

int

chunk_size

100

int

list

APC_LIST_ACTIVE

Constructs an `APCUIterator` `object`.

# Parameters

`search`  
Either a [PCRE](#book.pcre) regular expression that matches against APCu key names, given as a `string`. Or an `array` of `string`s with APCu key names. Or, optionally `null` to skip the search.

`format`  
The desired format, as configured with one or more of the [APC_ITER\_\*](#apcu.constants) constants.

`chunk_size`  
The chunk size. Must be a value greater than 0. The default value is 100.

`list`  
The type to list. Either pass in `APC_LIST_ACTIVE` or `APC_LIST_DELETED`.

# Examples

<div class="example">

<div class="title">

A `APCUIterator::__construct` example

</div>

```
<?php
foreach (new APCUIterator('/^counter\./') as $counter) {
    echo "$counter[key]: $counter[value]\n";
    apc_dec($counter['key'], $counter['value']);
}
?>

   
```

</div>

# See Also

apcu_exists

apcu_cache_info
