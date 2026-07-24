import { Component, type ErrorInfo, type ReactNode } from "react";

interface FeatureErrorBoundaryProps {
  children: ReactNode;
  featureName: string;
  onReset?: () => void;
}

interface FeatureErrorBoundaryState {
  hasError: boolean;
}

export class FeatureErrorBoundary extends Component<
  FeatureErrorBoundaryProps,
  FeatureErrorBoundaryState
> {
  state: FeatureErrorBoundaryState = {
    hasError: false,
  };

  static getDerivedStateFromError(): FeatureErrorBoundaryState {
    return { hasError: true };
  }

  componentDidCatch(_error: Error, _errorInfo: ErrorInfo) {
    // Raw error details are intentionally not rendered in fixture-mode UI.
  }

  render() {
    if (!this.state.hasError) {
      return this.props.children;
    }

    return (
      <section
        className="feature-error-boundary"
        role="alert"
        aria-label={`${this.props.featureName} 错误`}
      >
        <h2>{this.props.featureName} 暂时不可用</h2>
        <p>已隐藏原始错误，保留上次安全状态。</p>
        <button
          type="button"
          onClick={() => {
            this.props.onReset?.();
            this.setState({ hasError: false });
          }}
        >
          重试 {this.props.featureName}
        </button>
      </section>
    );
  }
}
