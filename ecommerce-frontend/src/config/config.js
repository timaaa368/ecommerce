export const config = {
  API: {
    auth: import.meta.env.VITE_API_AUTH || 'http://localhost:8001/api/v1',
    user: import.meta.env.VITE_API_USER || 'http://localhost:8002/api/v1',
    product: import.meta.env.VITE_API_PRODUCT || 'http://localhost:8003/api/v1',
    feed: import.meta.env.VITE_API_FEED || 'http://localhost:8007/api/v1/feed',
    cart: import.meta.env.VITE_API_CART || 'http://localhost:8005/api/v1',
    order: import.meta.env.VITE_API_ORDER || 'http://localhost:8004/api/v1',
  },

  APP_NAME: 'Shopify',

  MOCK: {
    auth: false,
    user: false,
    product: false,
    cart: false,
    order: false,
    customer: false,
  }
};