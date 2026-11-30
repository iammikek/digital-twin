<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/getresultcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::getResultCode

Return the result code of the last operation

# Description

    int Memcached::getResultCode()

`Memcached::getResultCode` returns one of the `Memcached::RES_*` constants that is the result of the last executed Memcached method.

# Parameters

# Return Values

Result code of the last Memcached operation.

# Examples

<div class="example">

<div class="title">

`Memcached::getResultCode` example

</div>

```
<?php
$m = new Memcached();
$m->addServer('localhost', 11211);

$m->add('foo', 'bar');
if ($m->getResultCode() == Memcached::RES_NOTSTORED) {
    /* ... */
}
?>

    
```

</div>
