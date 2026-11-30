<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdocument.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a Solr document retrieved from a query response.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SolrDocument

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

SolrDocument

</div>

<div data-wrapper="1" role="class">

ArrayAccess

</div>

<div data-wrapper="1" role="class">

Iterator

</div>

<div data-wrapper="1" role="class">

Serializable

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrDocument::SORT_DEFAULT

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrDocument::SORT_ASC

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrDocument::SORT_DESC

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrDocument::SORT_FIELD_NAME

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrDocument::SORT_FIELD_VALUE_COUNT

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrDocument::SORT_FIELD_BOOST_VALUE

</div>

<div data-wrapper="1" role="class">

4

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`SolrDocument::SORT_DEFAULT`  
Default mode for sorting fields within the document.

`SolrDocument::SORT_ASC`  
Sorts the fields in ascending order

`SolrDocument::SORT_DESC`  
Sorts the fields in descending order

`SolrDocument::SORT_FIELD_NAME`  
Sorts the fields by field name.

`SolrDocument::SORT_FIELD_VALUE_COUNT`  
Sorts the fields by number of values in each field.

`SolrDocument::SORT_FIELD_BOOST_VALUE`  
Sorts the fields by their boost values.

</div>
