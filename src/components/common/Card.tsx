import React, { forwardRef } from 'react';
import { motion } from 'framer-motion';
import { cn } from '@/lib/utils';

export interface CardProps extends Omit<React.ComponentPropsWithoutRef<typeof motion.div>, 'ref'> {
  variant?: 'default' | 'elevated' | 'bordered';
  hover?: boolean;
}

const Card = forwardRef<HTMLDivElement, CardProps>(
  ({ className, variant = 'default', hover = false, children, ...props }, ref) => {
    const baseStyles = 'rounded-xl p-6 transition-all';

    const variants = {
      default: 'bg-white shadow-custom',
      elevated: 'bg-white shadow-elevated',
      bordered: 'bg-white border border-gray-200',
    };

    const hoverStyles = hover
      ? 'hover:shadow-elevated hover:-translate-y-1 cursor-pointer'
      : '';

    return (
      <motion.div
        ref={ref}
        className={cn(baseStyles, variants[variant], hoverStyles, className)}
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.3 }}
        {...props}
      >
        {children}
      </motion.div>
    );
  }
);

Card.displayName = 'Card';

export default Card;
