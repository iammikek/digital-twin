<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/addboostquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::addBoostQuery

Adds a boost query field with value and optional boost (bq parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::addBoostQuery(string $field, string $value, [string $boost])

Adds a Boost Query field with value \[and boost\] (bq parameter)

# Parameters

`field`  

`value`  

`boost`  

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::addBoostQuery` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery("lucene");
$dismaxQuery
    ->addBoostQuery('cat', 'clothing', 2)
    ->addBoostQuery('cat', 'electronics', 5.1)
;
echo $dismaxQuery.PHP_EOL;
?>

   
```

    q=lucene&defType=edismax&bq=cat:clothing^2 cat:electronics^5.1

       

</div>

# See Also

SolrDisMaxQuery::removeBoostQuery

SolrDisMaxQuery::setBoostQuery
