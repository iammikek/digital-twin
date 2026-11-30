<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/setexpand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setExpand

Enables/Disables the Expand Component

# Description

    SolrQuery SolrQuery::setExpand(bool $value)

Enables/Disables the Expand Component.

# Parameters

`value`  
Bool flag

# Return Values

`SolrQuery`

# Examples

<div class="example">

<div class="title">

`SolrQuery::setExpand` example

</div>

```
<?php

$query = new SolrQuery('lucene');

$query
    ->setExpand(true)
    ->setExpandRows(50)
    ->setExpandQuery('text:product')
    ->addExpandFilterQuery('manu:apple')
    ->addExpandFilterQuery('inStock:true')
    ->addExpandSortField('score', SolrQuery::ORDER_DESC)
    ->addExpandSortField('title', SolrQuery::ORDER_ASC);

echo $query.PHP_EOL;

?>

   
```

    q=lucene&expand=true&expand.rows=50&expand.q=text:product&expand.fq=manu:apple&expand.fq=inStock:true&expand.sort=score desc,title asc

       

</div>

# See Also

SolrQuery::addExpandSortField

SolrQuery::removeExpandSortField

SolrQuery::setExpandRows

SolrQuery::setExpandQuery

SolrQuery::addExpandFilterQuery

SolrQuery::removeExpandFilterQuery
