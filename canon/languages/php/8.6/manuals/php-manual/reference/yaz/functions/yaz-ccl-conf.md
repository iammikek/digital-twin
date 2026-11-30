<!-- Source: PHP Documentation, php/doc-en, reference/yaz/functions/yaz-ccl-conf.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

yaz_ccl_conf

Configure CCL parser

# Description

    void yaz_ccl_conf(resource $id, array $config)

This function configures the CCL query parser for a server with definitions of access points (CCL qualifiers) and their mapping to RPN.

To map a specific CCL query to RPN afterwards call the `yaz_ccl_parse` function.

# Parameters

`id`  
The connection resource returned by `yaz_connect`.

`config`  
An array of configuration. Each key of the array is the name of a CCL field and the corresponding value holds a string that specifies a mapping to RPN.

The mapping is a sequence of attribute-type, attribute-value pairs. Attribute-type and attribute-value is separated by an equal sign (`=`). Each pair is separated by white space.

Additional information can be found on the [CCL](https://software.indexdata.com/yaz/doc/tools.html#CCL) page.

# Return Values

# Examples

In the example below, the CCL parser is configured to support three CCL fields: `ti`, `au` and `isbn`. Each field is mapped to their BIB-1 equivalent. It is assumed that variable `$id` is the connection ID.

<div class="example">

<div class="title">

CCL configuration

</div>

```
<?php
$fields = array(
  "ti" => "1=4",
  "au"   => "1=1",
  "isbn" => "1=7"
);
yaz_ccl_conf($id, $fields);
?>

   
```

</div>

# See Also

`yaz_ccl_parse`
