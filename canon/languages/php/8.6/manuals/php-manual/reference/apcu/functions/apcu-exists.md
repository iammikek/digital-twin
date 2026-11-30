<!-- Source: PHP Documentation, php/doc-en, reference/apcu/functions/apcu-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apcu_exists

Checks if entry exists

# Description

    bool apcu_exists(string $keys)

Checks if one or more APCu entries exist.

# Parameters

`keys`  
A `string`, or an `array` of strings, that contain keys.

# Return Values

Returns `true` if the key exists, otherwise `false` Or if an `array` was passed to `keys`, then an array is returned that contains all existing keys, or an empty array if none exist.

# Examples

<div class="example">

<div class="title">

`apcu_exists` example

</div>

```
<?php
$fruit  = 'apple';
$veggie = 'carrot';

apcu_store('foo', $fruit);
apcu_store('bar', $veggie);

if (apcu_exists('foo')) {
    echo "Foo exists: ";
    echo apcu_fetch('foo');
} else {
    echo "Foo does not exist";
}

echo PHP_EOL;
if (apcu_exists('baz')) {
    echo "Baz exists.";
} else {
    echo "Baz does not exist";
}

echo PHP_EOL;

$ret = apcu_exists(array('foo', 'donotexist', 'bar'));
var_dump($ret);

?>

   
```

    Foo exists: apple
    Baz does not exist
    array(2) {
      ["foo"]=>
      bool(true)
      ["bar"]=>
      bool(true)
    }

       

</div>

# See Also

apcu_cache_info

apcu_fetch
