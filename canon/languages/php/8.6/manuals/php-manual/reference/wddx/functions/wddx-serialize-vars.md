<!-- Source: PHP Documentation, php/doc-en, reference/wddx/functions/wddx-serialize-vars.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wddx_serialize_vars

Serialize variables into a WDDX packet

# Description

    string wddx_serialize_vars(mixed $var_name, mixed $var_names)

Creates a WDDX packet with a structure that contains the serialized representation of the passed variables.

# Parameters

This function takes a variable number of parameters.

`var_name`  
Can be either a string naming a variable or an array containing strings naming the variables or another array, etc.

`var_names`  

# Return Values

Returns the WDDX packet, or `false` on error.

# Examples

<div class="example">

<div class="title">

`wddx_serialize_vars` example

</div>

```
<?php
$a = 1;
$b = 5.5;
$c = array("blue", "orange", "violet");
$d = "colors";

$clvars = array("c", "d");
echo wddx_serialize_vars("a", "b", $clvars);
?>

    
```

    <wddxPacket version='1.0'><header/><data><struct><var name='a'><number>1</number></var>
    <var name='b'><number>5.5</number></var><var name='c'><array length='3'>
    <string>blue</string><string>orange</string><string>violet</string></array></var>
    <var name='d'><string>colors</string></var></struct></data></wddxPacket>

        

</div>
