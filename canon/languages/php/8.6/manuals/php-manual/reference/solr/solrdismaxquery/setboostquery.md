<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/setboostquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setBoostQuery

Directly Sets Boost Query Parameter (bq)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setBoostQuery(string $q)

Sets Boost Query Parameter (bq)

# Parameters

`q`  
query

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setBoostQuery` example

</div>

```
<?php
$dismaxQuery = new SolrDisMaxQuery("lucene");

$dismaxQuery->setBoostQuery('cat:electronics manu:local^2');
echo $dismaxQuery.PHP_EOL;
?>

   
```

    q=lucene&defType=edismax&bq=cat:electronics manu:local^2

       

</div>

# See Also

SolrDisMaxQuery::addBoostQuery

SolrDisMaxQuery::removeBoostQuery
