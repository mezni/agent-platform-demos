import { QueryClientClient, QueryClientProvider } from '@tanstack/react-query'
import { Provider as ToastProvider } from 'react-hot-toast'
import { Provider as ZustandProvider } from './store'

export const AppProviders = ({
  children,
}: React.PropsWithChildren<{}>) => {
  const queryClient = new QueryClientClient({
    defaultOptions: {
      queries: {
        refetchOnWindowFocus: false,
        staleTime: 30000,
      },
    },
  })

  return (
    <QueryClientProvider client={queryClient}>
      <ToastProvider>
        <ZustandProvider>{children}</ZustandProvider>
      </ToastProvider>
    </QueryClientProvider>
  )
}