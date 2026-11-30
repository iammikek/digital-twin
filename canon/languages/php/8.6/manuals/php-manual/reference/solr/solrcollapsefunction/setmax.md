<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrcollapsefunction/setmax.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrCollapseFunction::setMax

Selects the group heads by the max value of a numeric field or function query

# Description

    SolrCollapseFunction SolrCollapseFunction::setMax(string $max)

Selects the group heads by the max value of a numeric field or function query.

# Parameters

`max`  

# Return Values

`SolrCollapseFunction`

# Examples

<div class="example">

<div class="title">

`SolrCollapseFunction::setMax` example

</div>

```
<?php

$func = new SolrCollapseFunction('field_name');

$func->setMax('sum(cscore(),field(some_field))');

$query = new SolrQuery('*:*');

$query->collapse($func);

?>

   
```

</div>
