<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/removequeryfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::removeQueryField

Removes a Query Field (qf parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::removeQueryField(string $field)

Removes a Query Field (qf parameter) from the field list added by SolrDisMaxQuery::addQueryField

qf: When building DisjunctionMaxQueries from the user's query it specifies the fields to search in, and boosts for those fields.

# Parameters

`field`  
Field Name

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::removeQueryField` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery('lucene');
$dismaxQuery
    ->addQueryField('first', 3)
    ->addQueryField('second', 0.2)
    ->addQueryField('cat');
echo $dismaxQuery . PHP_EOL;
// remove field 'second'
echo $dismaxQuery->removeQueryField('second');
?>

   
```

    q=lucene&defType=edismax&qf=first^3 second^0.2 cat
    q=lucene&defType=edismax&qf=first^3 cat

       

</div>

# See Also

SolrDisMaxQuery::addQueryField
