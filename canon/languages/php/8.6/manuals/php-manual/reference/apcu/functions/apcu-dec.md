<!-- Source: PHP Documentation, php/doc-en, reference/apcu/functions/apcu-dec.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apcu_dec

Decrease a stored number

# Description

    int apcu_dec(string $key, [int $step = 1], [bool $success], [int $ttl = 0])

Decreases a stored integer value.

# Parameters

`key`  
The key of the value being decreased.

`step`  
The step, or value to decrease.

`success`  
Optionally pass the success or fail boolean value to this referenced variable.

`ttl`  
TTL to use if the operation inserts a new value (rather than decrementing an existing one).

# Return Values

Returns the current value of `key`'s value on success,

# Examples

<div class="example">

<div class="title">

`apcu_dec` example

</div>

```
<?php
echo "Let's do something with success", PHP_EOL;

apcu_store('anumber', 42);

echo apcu_fetch('anumber'), PHP_EOL;

echo apcu_dec('anumber'), PHP_EOL;
echo apcu_dec('anumber', 10), PHP_EOL;
echo apcu_dec('anumber', 10, $success), PHP_EOL;

var_dump($success);

echo "Now, let's fail", PHP_EOL, PHP_EOL;

apcu_store('astring', 'foo');

$ret = apcu_dec('astring', 1, $fail);

var_dump($ret);
var_dump($fail);
?>

   
```

    Let's do something with success
    42
    41
    31
    21
    bool(true)
    Now, let's fail

    bool(false)
    bool(false)

       

</div>

# See Also

apcu_inc
