<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel.runtime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Objects

<div data-wrapper="1" role="class">

Each runtime represents a single PHP thread, the thread is created (and bootstrapped) upon construction. The thread then waits for tasks to be scheduled: Scheduled tasks will be executed FIFO and then the thread will resume waiting until more tasks are scheduled, or it's closed, killed, or destroyed by the normal scoping rules of PHP objects.

</div>

> [!WARNING]
> When a runtime is destroyed by the normal scoping rules of PHP objects, it will first execute all of the tasks that were scheduled, and block while doing so.

# Runtime Bootstrapping

<div data-wrapper="1" role="class">

When a new runtime is created, it does not share code with the thread (or process) that created it. This means it doesn't have the same classes and functions loaded, nor the same autoloader set. In some cases, a very lightweight runtime is desirable because the tasks that will be scheduled do not need access to the code in the parent thread. In those cases where the tasks do need to access the same code, it is enough to set an autoloader as the bootstrap.

</div>

> [!NOTE]
> preloading may be used in conjunction with parallel, in this case preloaded code is available without bootstrapping

# Class synopsis

<div data-wrapper="1" role="class">

parallel\Runtime

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

parallel\Runtime

</div>

<div role="class" data-wrapper="1" role="comment">

Create

</div>

<div role="class" data-wrapper="1" role="comment">

Execute

</div>

<div role="class" data-wrapper="1" role="comment">

Join

</div>
