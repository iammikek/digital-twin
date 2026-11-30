<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrparams/setparam.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrParams::setParam

Sets the parameter to the specified value

# Description

    SolrParams SolrParams::setParam(string $name, string $value)

Sets the query parameter to the specified value. This is used for parameters that can only be specified once. Subsequent calls with the same parameter name will override the existing value

# Parameters

`name`  
Name of the parameter

`value`  
Value of the parameter

# Return Values

Returns a SolrParam object on success and `false` on value.

# Examples

<div class="example">

<div class="title">

SolrParams::setParam example

</div>

```
<?php

$param = new SolrParams();

$param->setParam('q', 'solr')->setParam('rows', 2);

?>

    
```

        

</div>
