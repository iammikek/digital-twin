<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/removeboostquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::removeBoostQuery

Removes a boost query partial by field name (bq)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::removeBoostQuery(string $field)

Removes a boost query partial from the existing query, only if SolrDisMaxQuery::addBoostQuery was used.

# Parameters

`field`  
Field Name

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::removeBoostQuery` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery("lucene");
$dismaxQuery
    ->addBoostQuery('cat', 'electronics', 5.1)
    ->addBoostQuery('cat', 'hard drive')
;
echo $dismaxQuery.PHP_EOL;
// now remove a query part with field 'cat'
$dismaxQuery
->removeBoostQuery('cat');
echo $dismaxQuery . PHP_EOL;

?>

   
```

    q=lucene&defType=edismax&bq=cat:electronics^5.1 cat:hard drive
    q=lucene&defType=edismax&bq=cat:hard drive

       

</div>

# See Also

SolrDisMaxQuery::addBoostQuery

SolrDisMaxQuery::setBoostQuery
