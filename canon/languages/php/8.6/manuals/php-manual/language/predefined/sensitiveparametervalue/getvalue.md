<!-- Source: PHP Documentation, php/doc-en, language/predefined/sensitiveparametervalue/getvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SensitiveParameterValue::getValue

Returns the sensitive value

# Description

    mixed SensitiveParameterValue::getValue()

Get the sensitive value.

# Parameters

# Return Values

The sensitive value.

# Examples

<div class="example">

<div class="title">

`SensitiveParameterValue::getValue` example

</div>

```
<?php
$s = new \SensitiveParameterValue('secret');

echo "The protected value is: ", $s->getValue(), "\n";
?>

    
```

    The protected value is: secret

        

</div>
