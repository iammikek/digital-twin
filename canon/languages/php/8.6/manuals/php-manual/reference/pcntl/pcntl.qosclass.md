<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/pcntl.qosclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The Pcntl\QosClass enum is used to specify the user process priority with `pcntl_setqos_class`.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

Pcntl

</div>

<div data-wrapper="1" role="enum">

QosClass

</div>

<div data-wrapper="1" role="enum">

UserInteractive

</div>

<div data-wrapper="1" role="enum">

Runs the process as the highest priority level.

</div>

<div data-wrapper="1" role="enum">

UserInitiated

</div>

<div data-wrapper="1" role="enum">

Runs the process at high priority level but below UserInteractive ones.

</div>

<div data-wrapper="1" role="enum">

Default

</div>

<div data-wrapper="1" role="enum">

Runs the process after all high-priority processes but before the low-priority ones.

</div>

<div data-wrapper="1" role="enum">

Utility

</div>

<div data-wrapper="1" role="enum">

Pcntl\QosClass::Utility description

</div>

<div data-wrapper="1" role="enum">

Background

</div>

<div data-wrapper="1" role="enum">

Runs the process after all high-priority ones had ran their courses.

</div>
