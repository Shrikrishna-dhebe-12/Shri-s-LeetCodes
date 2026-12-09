var cancellable = function(generator) {
    let cancelled = false;

    const cancel = () => {
        cancelled = true;
    };

    const promise = new Promise((resolve, reject) => {
        function step(method, arg) {
            let result;

            try {
                result = method.call(generator, arg);
            } catch (e) {
                reject(e);
                return;
            }

            const { value, done } = result;

            if (done) {
                resolve(value);
                return;
            }

            Promise.resolve(value)
                .then(v => {
                    if (cancelled) {
                        step(generator.throw, "Cancelled");
                    } else {
                        step(generator.next, v);
                    }
                })
                .catch(err => {
                    if (cancelled) {
                        step(generator.throw, "Cancelled");
                    } else {
                        step(generator.throw, err);
                    }
                });
        }

        step(generator.next);
    });

    return [cancel, promise];
};