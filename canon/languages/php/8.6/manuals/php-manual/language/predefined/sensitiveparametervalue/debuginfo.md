<!-- Source: PHP Documentation, php/doc-en, language/predefined/sensitiveparametervalue/debuginfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SensitiveParameterValue::\_\_debugInfo

Protects the sensitive value against accidental exposure

# Description

    array SensitiveParameterValue::__debugInfo()

Returns an empty `array` to protect the sensitive value against accidental exposure when using `var_dump`.

# Parameters

# Return Values

An empty `array`.

# Examples

<div class="example">

<div class="title">

Passing a `SensitiveParameterValue` object to `var_dump`

</div>

```
<?php
$s = new \SensitiveParameterValue('secret');

var_dump($s);
?>

    
```

    object(SensitiveParameterValue)#1 (0) {
    }

        

</div>
