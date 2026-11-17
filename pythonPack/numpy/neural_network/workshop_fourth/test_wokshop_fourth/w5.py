import numpy as np


# ---------------------------------------------------------------------------
# Framework from weeks 2-4 (unchanged)
# ---------------------------------------------------------------------------

class Block:
    """Basic processing unit. Subclasses override forward/backward (and update if trainable)."""

    def __init__(self, name="block"):
        self.name = name
        self.forward_in = None
        self.forward_out = None
        self.backward_in = None
        self.backward_out = None

    def forward(self, x):
        self.forward_in = x
        self.forward_out = x
        return self.forward_out

    def backward(self, grad):
        self.backward_in = grad
        self.backward_out = grad
        return self.backward_out

    def update(self, learning_rate):
        # Blocks without trainable parameters do nothing.
        pass


class Network:
    def __init__(self, layers=None, learning_rate=0.01):
        self.layers = list(layers) if layers is not None else []
        self.learning_rate = learning_rate

    def forward(self, x):
        for layer in self.layers:
            x = layer.forward(x)
        return x

    def backward(self, grad):
        for layer in reversed(self.layers):
            grad = layer.backward(grad)
        return grad

    def update(self, learning_rate=None):
        if learning_rate is None:
            learning_rate = self.learning_rate
        for layer in self.layers:
            layer.update(learning_rate)


class SquaredEuclideanLoss:
    def forward(self, pred, target):
        self.pred = np.asarray(pred, dtype=float)
        self.target = np.asarray(target, dtype=float)
        return float(np.sum((self.pred - self.target) ** 2))

    def backward(self):
        return 2.0 * (self.pred - self.target)


# ---------------------------------------------------------------------------
# Task 1: ConvKernel
# ---------------------------------------------------------------------------

class ConvKernel(Block):
    """Computes $f(X) = sum_ij (W \\circdot X)_{ij}$ for an input X of shape (k, k).

    forward() may be called several times, followed by the same number of
    backward() calls, before update() is called once. The k-th backward call
    belongs to the k-th forward call.
    """

    def __init__(self, kernel_size, name="convkernel"):
        super().__init__(name)
        if kernel_size < 1 or kernel_size % 2 == 0:
            raise ValueError("kernel_size must be a positive odd integer")
        self.kernel_size = kernel_size
        self.W = np.random.randn(kernel_size, kernel_size) / kernel_size
        self.grad_W = np.zeros_like(self.W)
        self.forward_in = []      # inputs of all forward calls since the last update
        self.backward_out = []    # outputs of all backward calls since the last update

    def forward(self, x):
        x = np.asarray(x, dtype=float)
        if x.shape != self.W.shape:
            raise ValueError(f"expected input of shape {self.W.shape}, got {x.shape}")
        self.forward_in.append(x)
        self.forward_out = np.array([np.sum(self.W * x)])
        return self.forward_out

    def backward(self, grad):
        e = float(np.asarray(grad, dtype=float).reshape(-1)[0])   # accepts shape (1,) or a scalar
        k = len(self.backward_out)
        if k >= len(self.forward_in):
            raise RuntimeError("backward() called more often than forward()")
        self.backward_in = e
        self.grad_W += e * self.forward_in[k]        # accumulate e_k X_k
        out = e * self.W                             # error signal e_k W
        self.backward_out.append(out)
        return out

    def update(self, learning_rate):
        self.W -= learning_rate * self.grad_W
        self.grad_W = np.zeros_like(self.W)
        self.forward_in = []
        self.backward_out = []


# ---------------------------------------------------------------------------
# Task 2: ConvLayer
# ---------------------------------------------------------------------------

class ConvLayer(Block):
    """Slides a ConvKernel over a zero-padded 2D input, one pixel at a time."""

    def __init__(self, kernel, padding=0, name="convlayer"):
        super().__init__(name)
        if padding < 0:
            raise ValueError("padding must be non-negative")
        self.kernel = kernel
        self.padding = padding
        self.input_shapes = []    # input shape of every forward call, consumed in order by backward

    def output_shape(self, input_shape):
        k, p = self.kernel.kernel_size, self.padding
        return tuple(n + 2 * p - k + 1 for n in input_shape)

    def forward(self, x):
        x = np.asarray(x, dtype=float)
        if x.ndim != 2:
            raise ValueError("ConvLayer expects a 2-dimensional input")
        out_shape = self.output_shape(x.shape)
        if min(out_shape) < 1:
            raise ValueError("input is too small for this kernel_size and padding")
        k = self.kernel.kernel_size
        x_pad = np.pad(x, self.padding)
        out = np.zeros(out_shape)
        for i in range(out_shape[0]):
            for j in range(out_shape[1]):
                out[i, j] = self.kernel.forward(x_pad[i:i + k, j:j + k])[0]
        self.input_shapes.append(x.shape)
        self.forward_in = x
        self.forward_out = out
        return out

    def backward(self, grad):
        grad = np.asarray(grad, dtype=float)
        if not self.input_shapes:
            raise RuntimeError("backward() called more often than forward()")
        in_shape = self.input_shapes.pop(0)
        if grad.shape != self.output_shape(in_shape):
            raise ValueError(f"expected error signal of shape {self.output_shape(in_shape)}, got {grad.shape}")
        k, p = self.kernel.kernel_size, self.padding
        grad_pad = np.zeros((in_shape[0] + 2 * p, in_shape[1] + 2 * p))
        for i in range(grad.shape[0]):               # same order as in forward()
            for j in range(grad.shape[1]):
                grad_pad[i:i + k, j:j + k] += self.kernel.backward(np.array([grad[i, j]]))
        out = grad_pad[p:p + in_shape[0], p:p + in_shape[1]]   # crop the padding
        self.backward_in = grad
        self.backward_out = out
        return out

    def update(self, learning_rate):
        self.kernel.update(learning_rate)
        self.input_shapes = []


# ---------------------------------------------------------------------------
# Task 3: MultiConvLayer
# ---------------------------------------------------------------------------

class MultiConvLayer(Block):
    """Applies one dedicated ConvLayer (head) to each channel of a (channels, y, z) input."""

    def __init__(self, n_channels, kernel_size, padding=0, name="multiconvlayer"):
        super().__init__(name)
        self.heads = [ConvLayer(ConvKernel(kernel_size), padding) for _ in range(n_channels)]

    def forward(self, x):
        x = np.asarray(x, dtype=float)
        if x.ndim != 3 or x.shape[0] != len(self.heads):
            raise ValueError(f"expected input of shape ({len(self.heads)}, y, z), got {x.shape}")
        out = np.stack([head.forward(channel) for head, channel in zip(self.heads, x)])
        self.forward_in = x
        self.forward_out = out
        return out

    def backward(self, grad):
        grad = np.asarray(grad, dtype=float)
        if grad.ndim != 3 or grad.shape[0] != len(self.heads):
            raise ValueError(f"expected error signal of shape ({len(self.heads)}, y', z'), got {grad.shape}")
        out = np.stack([head.backward(g) for head, g in zip(self.heads, grad)])
        self.backward_in = grad
        self.backward_out = out
        return out

    def update(self, learning_rate):
        for head in self.heads:
            head.update(learning_rate)