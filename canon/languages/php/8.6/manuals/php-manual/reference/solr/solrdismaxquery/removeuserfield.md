<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/removeuserfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::removeUserField

Removes a field from The User Fields Parameter (uf)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::removeUserField(string $field)

Removes a field from The User Fields Parameter (uf)

# Parameters

`field`  
Field Name

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::removeUserField` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery('lucene');
$dismaxQuery
->addUserField('cat')
->addUserField('text')
->addUserField('*_dt')
;
echo $dismaxQuery.PHP_EOL;

// remove field named 'text'
$dismaxQuery
->removeUserField('text');
echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=%s&uf=cat text *_dt
    q=lucene&defType=%s&uf=cat *_dt

       

</div>

# See Also

SolrDisMaxQuery::addUserField

SolrDisMaxQuery::setUserFields
