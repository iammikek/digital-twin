<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/adduserfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::addUserField

Adds a field to User Fields Parameter (uf)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::addUserField(string $field)

Adds a field to The User Fields Parameter (uf)

# Parameters

`field`  
Field Name

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::addUserField` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery('lucene');
$dismaxQuery
->addUserField('cat')
->addUserField('text')
->addUserField('*_dt');

echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=edismax&uf=cat text *_dt

       

</div>

# See Also

SolrDisMaxQuery::removeUserField

SolrDisMaxQuery::setUserFields
