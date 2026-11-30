<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/getresultmessage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::getResultMessage

Return the message describing the result of the last operation

# Description

    string Memcached::getResultMessage()

`Memcached::getResultMessage` returns a string that describes the result code of the last executed Memcached method.

# Parameters

# Return Values

Message describing the result of the last Memcached operation.

# Examples

<div class="example">

<div class="title">

`Memcached::getResultMessage` example

</div>

```
<?php
$m = new Memcached();
$m->addServer('localhost', 11211);

$m->add('foo', 'bar'); // first time should succeed
$m->add('foo', 'bar');
echo $m->getResultMessage(),"\n";
?>

    
```

    NOT STORED

        

</div>
