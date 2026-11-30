<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp/setstringoutputformat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SNMP::setStringOutputFormat

Set the output format of string values of the session

# Description

    bool SNMP::setStringOutputFormat(Snmp\StringOutput $format)

Sets the format in which the string values returned by the requests of this session are printed. The format only applies to string values whose MIB object has no `DISPLAY-HINT`.

It does not change the format used by the other sessions, nor by functions such as `snmp2_get`; use `snmp_set_string_output_format` for those.

# Parameters

`format`  
The format to use. See Snmp\StringOutput for the available formats.

# Return Values

# Examples

<div class="example">

<div class="title">

Printing a binary string as text

</div>

```
<?php

$session = new SNMP(SNMP::VERSION_2c, 'localhost', 'public');
$session->setStringOutputFormat(Snmp\StringOutput::Ascii);

echo $session->get('SNMP-FRAMEWORK-MIB::snmpEngineID.0'), PHP_EOL;

?>

   
```

    STRING: ".........&{.j...."

       

</div>

# See Also

Snmp\StringOutput

SNMP::setOidOutputFormat

snmp_set_string_output_format
