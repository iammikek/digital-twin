<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrcollapsefunction/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrCollapseFunction::\_\_construct

Constructor

# Description

public

SolrCollapseFunction::\_\_construct

string

field

Collapse Function constructor

# Parameters

`field`  
The field name to collapse on.

In order to collapse a result. The field type must be a single valued String, Int or Float.

# Examples

<div class="example">

<div class="title">

`SolrCollapseFunction::__construct` example

</div>

```
<?php

include "bootstrap.php";

$options = array
(
    'hostname' => SOLR_SERVER_HOSTNAME,
    'login'    => SOLR_SERVER_USERNAME,
    'password' => SOLR_SERVER_PASSWORD,
    'port'     => SOLR_SERVER_PORT,
    'path'     => SOLR_SERVER_PATH
);

$client = new SolrClient($options);

$query = new SolrQuery('*:*');

$func = new SolrCollapseFunction('field_name');

$func->setMax('sum(cscore(),field(some_other_field))');
$func->setSize(100);
$func->setNullPolicy(SolrCollapseFunction::NULLPOLICY_EXPAND);

$query->collapse($func);

$queryResponse = $client->query($query);

$response = $queryResponse->getResponse();

print_r($response);

?>

   
```

</div>

# See Also

SolrQuery::collapse
