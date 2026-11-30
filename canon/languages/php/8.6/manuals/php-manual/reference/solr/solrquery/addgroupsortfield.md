<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/addgroupsortfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::addGroupSortField

Add a group sort field (group.sort parameter)

# Description

    SolrQuery SolrQuery::addGroupSortField(string $field, [int $order])

Allow sorting group documents, using group sort field (group.sort parameter).

# Parameters

`field`  
Field name

`order`  
Order ASC/DESC, utilizes SolrQuery::ORDER\_\* constants

# Return Values

# Examples

<div class="example">

<div class="title">

`SolrQuery::addGroupSortField` example

</div>

```
<?php

$solrQuery = new SolrQuery('*:*');
$solrQuery
    ->setGroup(true)
    ->addGroupSortField('price', SolrQuery::ORDER_ASC);
    
echo $solrQuery; 
?>

   
```

    q=*:*&group=true&group.sort=price asc

       

</div>

# See Also

SolrQuery::setGroup

SolrQuery::addGroupField

SolrQuery::addGroupFunction

SolrQuery::addGroupQuery

SolrQuery::setGroupFacet

SolrQuery::setGroupOffset

SolrQuery::setGroupLimit

SolrQuery::setGroupMain

SolrQuery::setGroupNGroups

SolrQuery::setGroupTruncate

SolrQuery::setGroupFormat

SolrQuery::setGroupCachePercent
