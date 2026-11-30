<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/addqueryfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::addQueryField

Add a query field with optional boost (qf parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::addQueryField(string $field, [string $boost])

Add a query field with optional boost (qf parameter)

# Parameters

`field`  
field name

`boost`  
Boost value. Boosts documents with matching terms.

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::addQueryField` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery("lucene");
$dismaxQuery
    ->addQueryField("location", 4)
    ->addQueryField("price")
    ->addQueryField("sku")
    ->addQueryField("title",3.4)
;
echo $dismaxQuery;

?>

   
```

    q=lucene&defType=edismax&qf=location^4 price sku title^3.4

       

</div>

# See Also

SolrDisMaxQuery::removeQueryField
