<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3stmt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A class that handles prepared statements for the SQLite 3 extension. Instances are obtained from SQLite3::prepare. Calling SQLite3Stmt::execute runs the query and returns a `SQLite3Result` for result sets.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SQLite3Stmt

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SQLite3Stmt::EXPLAIN_MODE_PREPARED

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SQLite3Stmt::EXPLAIN_MODE_EXPLAIN

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SQLite3Stmt::EXPLAIN_MODE_EXPLAIN_QUERY_PLAN

</div>

<div data-wrapper="1" role="class">

2

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`SQLite3Stmt::EXPLAIN_MODE_PREPARED`  
The statement operates in normal prepared statement mode (no `EXPLAIN`). Available as of PHP 8.5.0, when compiled against libsqlite \>= 3.43.0.

`SQLite3Stmt::EXPLAIN_MODE_EXPLAIN`  
The statement operates as if prefixed with `EXPLAIN`, returning opcode information from the virtual machine. Available as of PHP 8.5.0, when compiled against libsqlite \>= 3.43.0.

`SQLite3Stmt::EXPLAIN_MODE_EXPLAIN_QUERY_PLAN`  
The statement operates as if prefixed with `EXPLAIN QUERY PLAN`, returning high-level query plan information. Available as of PHP 8.5.0, when compiled against libsqlite \>= 3.43.0.

</div>
