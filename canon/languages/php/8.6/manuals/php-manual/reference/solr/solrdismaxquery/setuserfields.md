<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/setuserfields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setUserFields

Sets User Fields parameter (uf)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setUserFields(string $fields)

Sets User Fields parameter (uf)

User Fields: Specifies which schema fields the end user shall be allowed to query.

# Parameters

`fields`  
Fields names separated by space

This parameter supports wildcards.

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setUserFields` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery('lucene');
$dismaxQuery->setUserFields('field1 field2 *_txt');
echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=edismax&uf=field1 field2 *_txt

       

</div>

# See Also

SolrDisMaxQuery::addUserField

SolrDisMaxQuery::removeUserField
