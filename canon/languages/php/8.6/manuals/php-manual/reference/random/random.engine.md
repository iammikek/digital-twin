<!-- Source: PHP Documentation, php/doc-en, reference/random/random.engine.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A `Random\Engine` provides a low-level source of randomness by returning random bytes that are consumed by high-level APIs to perform their operations. The `Random\Engine` interface allows swapping out the algorithm used to generate randomness, because each algorithm makes different tradeoffs to fit specific use-cases. Some algorithms are very fast, but generate lower-quality randomness, whereas other algorithms are slower, but generate better randomness, up to cryptographically secure randomness as provided by the `Random\Engine\Secure` engine.

</div>

<div data-wrapper="1" role="class">

PHP provides several `Random\Engine`s out of the box to accommodate different use-cases. The `Random\Engine\Secure` engine that is backed by a CSPRNG is the recommended safe default choice, unless the application requires either reproducible sequences or very high performance.

</div>

# Interface synopsis

<div data-wrapper="1" role="class">

Random

</div>

<div data-wrapper="1" role="class">

Engine

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>
